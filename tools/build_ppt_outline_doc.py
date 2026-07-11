import html
import os
import zipfile


OUT = os.path.join("docs", "NoiDung_CanLam_PPT.docx")


def esc(text):
    return html.escape(text, quote=False)


def p(text="", style=None, num=None):
    ppr = ""
    if style or num is not None:
        parts = []
        if style:
            parts.append(f'<w:pStyle w:val="{style}"/>')
        if num is not None:
            parts.append(
                f'<w:numPr><w:ilvl w:val="0"/><w:numId w:val="{num}"/></w:numPr>'
            )
        ppr = "<w:pPr>" + "".join(parts) + "</w:pPr>"
    return (
        "<w:p>"
        + ppr
        + f"<w:r><w:t xml:space=\"preserve\">{esc(text)}</w:t></w:r>"
        + "</w:p>"
    )


def page_break():
    return '<w:p><w:r><w:br w:type="page"/></w:r></w:p>'


def slide(title, owner, on_slide, visuals, speaker_notes):
    blocks = [
        p(title, "Heading1"),
        p(f"Người phụ trách trình bày: {owner}", "Meta"),
        p("Nội dung cần đưa lên slide", "Heading2"),
    ]
    blocks += [p(item, num=1) for item in on_slide]
    blocks.append(p("Hình minh họa / bằng chứng nên chèn", "Heading2"))
    blocks += [p(item, num=1) for item in visuals]
    blocks.append(p("Lời thoại gợi ý khi thuyết trình", "Heading2"))
    blocks += [p(item, num=1) for item in speaker_notes]
    blocks.append(page_break())
    return blocks


slides = [
    (
        "Slide 1 - Trang bìa",
        "Phúc",
        [
            "Tên đồ án: Process Scheduling Simulator",
            "Môn: Hệ Điều Hành",
            "Nhóm: Huỳnh Hoàn Phúc, Trần Quang Sơn, Nguyễn Phú Thịnh, Phạm Tuấn Khanh, Nguyễn Chí Khanh",
            "Ngày bảo vệ: 16/07/2026",
        ],
        [
            "Ảnh giao diện visualizer hoặc Gantt chart tổng quan.",
            "Logo trường/lớp nếu nhóm có mẫu slide chung.",
        ],
        [
            "Giới thiệu ngắn mục tiêu: chương trình C mô phỏng 4 thuật toán lập lịch CPU và tài nguyên R.",
            "Nói rõ nhóm có cả bản console và giao diện visualizer để demo dễ hiểu.",
        ],
    ),
    (
        "Slide 2 - Yêu cầu đề bài",
        "Phúc",
        [
            "Chương trình C đọc input file và xuất output file dạng text.",
            "Nhận tham số dòng lệnh: input, output, algorithm, quantum tùy chọn.",
            "4 thuật toán: FCFS, RR, SJF, SRTN.",
            "Mỗi process có thể dùng CPU và tài nguyên R nhiều lần.",
            "Resource R chỉ có 1, được lập lịch theo FCFS.",
            "Khi xung đột vào ready queue, process mới đến được ưu tiên.",
        ],
        [
            "Chụp lại đoạn đề bài quan trọng hoặc tự vẽ checklist requirement.",
        ],
        [
            "Slide này để chứng minh nhóm hiểu đúng đề, không chỉ code theo cảm tính.",
            "Nhấn mạnh 2 điểm dễ bị hỏi: R dùng FCFS và process có nhiều CPU/R burst xen kẽ.",
        ],
    ),
    (
        "Slide 3 - Input / Output Format",
        "Phúc",
        [
            "Input: dòng 1 là số process N.",
            "Mỗi dòng tiếp theo: arrival time, sau đó là dãy burst CPU/R xen kẽ.",
            "Output: dòng 1 là Gantt chart CPU, dòng 2 là Gantt chart Resource R.",
            "Process idle được ký hiệu bằng dấu _.",
        ],
        [
            "Dùng input mẫu test1.txt và output FCFS khớp đề bài.",
            "Chèn ảnh 2 dòng Gantt chart từ console hoặc output file.",
        ],
        [
            "Giải thích nhanh ví dụ: P1 có arrival 0, CPU 5, R 3, CPU 4.",
            "Nói rõ chương trình không in tên P1/P2 mà in id 1/2/3 theo đúng format đề.",
        ],
    ),
    (
        "Slide 4 - Kiến trúc chương trình",
        "Phúc",
        [
            "main.c: đọc tham số, gọi parser, chọn thuật toán, gọi output.",
            "parser.c: đọc input file thành mảng Process.",
            "process.h: định nghĩa struct Process dùng chung.",
            "resource.c: quản lý hàng đợi tài nguyên R.",
            "fcfs.c, rr.c, sjf.c, srtn.c: 4 thuật toán.",
            "output.c: ghi Gantt chart ra file.",
        ],
        [
            "Sơ đồ module: main -> parser -> algorithm + resource -> output.",
            "Chụp cây thư mục src/.",
        ],
        [
            "Nói đây là thiết kế module hóa để mỗi thành viên làm độc lập nhưng ghép được.",
            "Nếu bị hỏi luồng chạy, đi từ argc/argv tới output file.",
        ],
    ),
    (
        "Slide 5 - Struct Process và luồng trạng thái",
        "Phúc",
        [
            "Process gồm: id, arrival_time, bursts[], num_bursts, current_burst, remaining, finished.",
            "bursts[] lưu xen kẽ CPU/R theo đúng thứ tự input.",
            "current_burst cho biết process đang ở CPU burst hay R burst nào.",
            "remaining giảm mỗi tick để mô phỏng thời gian thực thi.",
            "State flow: New -> Ready -> Running -> Waiting for R -> Ready -> Terminated.",
        ],
        [
            "Chèn đoạn struct Process trong process.h.",
            "Vẽ state diagram đơn giản.",
        ],
        [
            "Nhấn mạnh vì đề cho CPU/R dùng nhiều lần, dùng mảng bursts[] sẽ linh hoạt hơn tạo nhiều biến cố định.",
            "Giải thích index chẵn là CPU, index lẻ là R nếu muốn nói sâu.",
        ],
    ),
    (
        "Slide 6 - Cơ chế mô phỏng theo từng đơn vị thời gian",
        "Phúc",
        [
            "Mỗi vòng lặp tương ứng 1 đơn vị thời gian t.",
            "Kiểm tra CPU/R hoàn thành burst.",
            "Đưa process mới đến vào ready queue.",
            "Đưa process vừa xong R quay lại ready queue nếu còn CPU burst.",
            "Chọn process cho CPU theo thuật toán hiện tại.",
            "Chọn process cho R theo FCFS.",
            "Ghi gantt_cpu[t], gantt_r[t], sau đó giảm remaining.",
        ],
        [
            "Sơ đồ timeline hoặc pseudo-code 8 bước.",
        ],
        [
            "Đây là slide xương sống. Các thuật toán khác nhau chủ yếu ở bước chọn process cho CPU.",
            "Nói rõ rule conflict: new arrivals được enqueue trước process từ R hoặc process bị preempt.",
        ],
    ),
    (
        "Slide 7 - Thuật toán FCFS",
        "Sơn",
        [
            "FCFS chọn process đầu tiên trong ready queue.",
            "Non-preemptive: đã chạy CPU thì chạy hết CPU burst hiện tại.",
            "Khi xong CPU burst, process chuyển sang R queue nếu còn R burst.",
            "R cũng dùng FCFS, nên process đến R trước dùng R trước.",
        ],
        [
            "Chèn Gantt chart test1 FCFS, vì output khớp mẫu đề bài.",
            "Có thể chèn đoạn code chọn ready[0].",
        ],
        [
            "Giải thích ưu điểm: đơn giản, dễ hiểu.",
            "Nhược điểm: convoy effect, process burst dài có thể làm process sau chờ lâu.",
        ],
    ),
    (
        "Slide 8 - Thuật toán Round Robin",
        "Thịnh",
        [
            "RR dùng time quantum, mặc định quantum = 2.",
            "Nếu chạy hết quantum mà CPU burst chưa xong, process bị preempt và về cuối ready queue.",
            "Nếu CPU burst xong trước quantum, process chuyển sang R hoặc kết thúc.",
            "Quantum có thể truyền bằng tham số thứ 4.",
        ],
        [
            "Chèn Gantt chart RR với quantum = 2 hoặc quantum = 3.",
            "Chèn ảnh command: ./scheduler input.txt output.txt 2 3.",
        ],
        [
            "Nói RR công bằng hơn FCFS vì mỗi process có lượt chạy theo quantum.",
            "Nếu quantum quá nhỏ thì context switch nhiều; nếu quá lớn thì gần giống FCFS.",
        ],
    ),
    (
        "Slide 9 - Thuật toán SJF",
        "Tuấn Khanh",
        [
            "SJF chọn process có CPU burst hiện tại ngắn nhất trong ready queue.",
            "Non-preemptive: process đang chạy không bị cướp CPU.",
            "Nếu burst bằng nhau, giữ thứ tự trong ready queue.",
            "Ready queue vẫn tôn trọng rule: process mới đến được đưa vào trước khi xử lý return/preempt cùng thời điểm.",
        ],
        [
            "Chèn Gantt chart SJF test1 sau khi đã cập nhật expected.",
            "Chèn so sánh ngắn SJF vs SRTN.",
        ],
        [
            "Phải nói rõ 'shortest' là CPU burst hiện tại, không phải tổng CPU/R burst.",
            "Nhược điểm: có thể gây starvation cho process burst dài nếu liên tục có process ngắn đến.",
        ],
    ),
    (
        "Slide 10 - Thuật toán SRTN",
        "Phúc",
        [
            "SRTN là phiên bản preemptive của SJF.",
            "Mỗi tick kiểm tra process nào có remaining time nhỏ nhất.",
            "Nếu process mới có remaining nhỏ hơn process đang chạy, CPU bị preempt.",
            "Nếu remaining bằng nhau, không preempt để tránh đổi CPU không cần thiết.",
        ],
        [
            "Chèn Gantt chart SRTN test1.",
            "Chèn ví dụ SRTN chọn P3 trước P2 do remaining 3 < 4.",
        ],
        [
            "Nói điểm khác SJF: SJF chỉ chọn khi CPU rảnh, SRTN có thể chọn lại sau mỗi tick.",
            "Nếu bị hỏi code, chỉ vào phần tìm best remaining và điều kiện preempt.",
        ],
    ),
    (
        "Slide 11 - Resource R Scheduling",
        "Sơn",
        [
            "Hệ thống chỉ có 1 tài nguyên R.",
            "Resource queue hoạt động FIFO/FCFS.",
            "CPU và R có thể chạy song song trên 2 Gantt chart khác nhau.",
            "Process đang dùng R không nằm trong ready queue CPU.",
            "Khi xong R, nếu còn CPU burst thì quay lại ready queue.",
        ],
        [
            "Chèn Gantt chart 2 dòng CPU/R để thấy CPU và R chạy độc lập.",
            "Chèn sơ đồ CPU queue và R queue.",
        ],
        [
            "Nói rõ R không dùng SJF/RR/SRTN, luôn FCFS theo đề.",
            "Nếu R idle thì output dòng R ghi _.",
        ],
    ),
    (
        "Slide 12 - Testing và kết quả",
        "Chí Khanh",
        [
            "Đã có 10 test case regression trong thư mục tests/.",
            "Bao phủ: input mẫu đề bài, RR quantum tùy chỉnh, CPU-only, same arrival, nhiều CPU/R burst.",
            "Compile bằng gcc -Wall -Wextra -std=c99 không warning.",
            "Kết quả hiện tại: PASS 10/10.",
        ],
        [
            "Chụp màn hình chạy powershell -ExecutionPolicy Bypass -File .\\run_tests.ps1.",
            "Chèn bảng test case ngắn: tên test, thuật toán, mục tiêu kiểm thử.",
        ],
        [
            "Nhấn mạnh test không chỉ chạy cho vui mà dùng expected output để so sánh.",
            "Nên chuẩn bị 1 test case vẽ tay để giảng viên hỏi là giải thích được.",
        ],
    ),
    (
        "Slide 13 - Demo giao diện visualizer",
        "Phúc hoặc Chí Khanh",
        [
            "File visualizer.html cho phép nhập input, chọn algorithm, quantum.",
            "Hiển thị Gantt chart CPU/R bằng màu.",
            "Hiển thị thống kê completion, turnaround, waiting.",
            "Dùng để minh họa trực quan khi bảo vệ.",
        ],
        [
            "Chụp giao diện visualizer đang chạy với input mẫu.",
            "Có thể quay màn hình ngắn nếu lớp cho phép demo live.",
        ],
        [
            "Nói đây là phần hỗ trợ trình bày, còn yêu cầu chính vẫn là chương trình C.",
            "Khi demo live, chạy console trước rồi mới mở visualizer để tránh bị hiểu nhầm là nộp web thay cho C.",
        ],
    ),
    (
        "Slide 14 - Giới hạn, giả định và hướng mở rộng",
        "Phúc",
        [
            "Giới hạn MAX_PROCESSES = 100, MAX_BURSTS = 50, MAX_TIME = 10000.",
            "Input cần là số nguyên hợp lệ, burst time dương.",
            "Output trim trailing idle theo từng dòng CPU/R giống format mẫu.",
            "Có thể mở rộng: tính thêm CPU utilization, throughput, biểu đồ so sánh thuật toán.",
        ],
        [
            "Không cần hình phức tạp; dùng checklist ngắn.",
        ],
        [
            "Nói thẳng các giới hạn là để chương trình C đơn giản, dễ kiểm chứng trong phạm vi đồ án.",
            "Nếu giảng viên hỏi case lớn hơn MAX_TIME, trả lời có thể tăng hằng hoặc cấp phát động.",
        ],
    ),
    (
        "Slide 15 - Kết luận và phân công",
        "Cả nhóm",
        [
            "Đồ án đáp ứng các yêu cầu chính: 4 thuật toán, input/output file, command-line parameters, Resource R FCFS.",
            "Code được module hóa theo thành viên.",
            "Có tài liệu giải thích và bộ test để chuẩn bị vấn đáp.",
            "Mỗi thành viên chịu trách nhiệm nắm rõ module của mình.",
        ],
        [
            "Chèn bảng phân công 5 thành viên.",
            "Chèn QR/link GitHub nếu muốn.",
        ],
        [
            "Kết lại ngắn gọn, sau đó chuyển sang Q&A.",
            "Không để một người trả lời hết; ai phụ trách module nào thì người đó trả lời.",
        ],
    ),
]


body = [
    p("Nội dung cần làm PowerPoint", "Title"),
    p("Đồ án Process Scheduling Simulator - bản chia slide cho nhóm chuẩn bị bảo vệ ngày 16/07/2026", "Subtitle"),
    p("Mục tiêu của file này", "Heading1"),
    p(
        "File này là dàn ý nội dung PPT. Nhóm có thể copy từng slide sang PowerPoint, "
        "chèn hình minh họa từ code/console/visualizer, rồi phân công người trình bày.",
        "Body",
    ),
    p("Kết quả rà soát hiện trạng", "Heading1"),
    p("Đã đáp ứng: chương trình C, 4 thuật toán FCFS/RR/SJF/SRTN, đọc input, ghi output, tham số dòng lệnh, Resource R dùng FCFS.", num=1),
    p("Đã kiểm tra: compile gcc -Wall -Wextra -std=c99 thành công, bộ test PowerShell PASS 10/10.", num=1),
    p("Đã chỉnh thêm: README không lỗi encoding, output luôn có dòng R, SJF tie-break giữ đúng thứ tự ready queue.", num=1),
    p("Cần nhớ khi bảo vệ: visualizer chỉ là công cụ demo phụ; sản phẩm chính vẫn là chương trình C chạy terminal.", num=1),
    page_break(),
]

for item in slides:
    body.extend(slide(*item))

body.append(p("Checklist trước khi làm PPT", "Heading1"))
for item in [
    "Mỗi người đọc lại phần module của mình trong GiaiThich_Code_ChiTiet.docx.",
    "Mỗi thuật toán chuẩn bị ít nhất 1 ví dụ Gantt chart có thể giải thích bằng tay.",
    "Slide demo phải có cả command terminal và output file.",
    "Không đưa quá nhiều code lên slide; chỉ chèn đoạn ngắn đúng điểm bị hỏi.",
    "Chạy lại tests/run_tests.ps1 trước khi chụp màn hình kết quả.",
]:
    body.append(p(item, num=1))

document_xml = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
            xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
  <w:body>
    {''.join(body)}
    <w:sectPr>
      <w:pgSz w:w="12240" w:h="15840"/>
      <w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" w:header="708" w:footer="708" w:gutter="0"/>
    </w:sectPr>
  </w:body>
</w:document>
'''

styles_xml = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:docDefaults>
    <w:rPrDefault><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/><w:sz w:val="22"/></w:rPr></w:rPrDefault>
    <w:pPrDefault><w:pPr><w:spacing w:after="120" w:line="264" w:lineRule="auto"/></w:pPr></w:pPrDefault>
  </w:docDefaults>
  <w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>
  <w:style w:type="paragraph" w:styleId="Title"><w:name w:val="Title"/><w:basedOn w:val="Normal"/><w:qFormat/><w:pPr><w:spacing w:after="180"/></w:pPr><w:rPr><w:b/><w:color w:val="0B2545"/><w:sz w:val="52"/></w:rPr></w:style>
  <w:style w:type="paragraph" w:styleId="Subtitle"><w:name w:val="Subtitle"/><w:basedOn w:val="Normal"/><w:qFormat/><w:pPr><w:spacing w:after="240"/></w:pPr><w:rPr><w:color w:val="555555"/><w:sz w:val="24"/></w:rPr></w:style>
  <w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/><w:pPr><w:keepNext/><w:spacing w:before="320" w:after="160"/></w:pPr><w:rPr><w:b/><w:color w:val="2E74B5"/><w:sz w:val="32"/></w:rPr></w:style>
  <w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/><w:pPr><w:keepNext/><w:spacing w:before="220" w:after="100"/></w:pPr><w:rPr><w:b/><w:color w:val="1F4D78"/><w:sz w:val="26"/></w:rPr></w:style>
  <w:style w:type="paragraph" w:styleId="Meta"><w:name w:val="Meta"/><w:basedOn w:val="Normal"/><w:pPr><w:spacing w:after="120"/></w:pPr><w:rPr><w:i/><w:color w:val="555555"/></w:rPr></w:style>
  <w:style w:type="paragraph" w:styleId="Body"><w:name w:val="Body"/><w:basedOn w:val="Normal"/><w:qFormat/></w:style>
</w:styles>
'''

numbering_xml = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:numbering xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:abstractNum w:abstractNumId="1">
    <w:multiLevelType w:val="singleLevel"/>
    <w:lvl w:ilvl="0">
      <w:start w:val="1"/>
      <w:numFmt w:val="bullet"/>
      <w:lvlText w:val="•"/>
      <w:lvlJc w:val="left"/>
      <w:pPr><w:tabs><w:tab w:val="num" w:pos="720"/></w:tabs><w:ind w:left="720" w:hanging="360"/></w:pPr>
    </w:lvl>
  </w:abstractNum>
  <w:num w:numId="1"><w:abstractNumId w:val="1"/></w:num>
</w:numbering>
'''

rels_xml = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>
'''

doc_rels_xml = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/numbering" Target="numbering.xml"/>
</Relationships>
'''

content_types_xml = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
  <Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
  <Override PartName="/word/numbering.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/>
</Types>
'''

os.makedirs("docs", exist_ok=True)
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("[Content_Types].xml", content_types_xml)
    z.writestr("_rels/.rels", rels_xml)
    z.writestr("word/_rels/document.xml.rels", doc_rels_xml)
    z.writestr("word/document.xml", document_xml)
    z.writestr("word/styles.xml", styles_xml)
    z.writestr("word/numbering.xml", numbering_xml)

print(OUT)
