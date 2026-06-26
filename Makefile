CC = gcc
CFLAGS = -Wall -Wextra -std=c99
SRC = src/main.c src/process.c src/parser.c src/output.c src/resource.c \
      src/fcfs.c src/rr.c src/sjf.c src/srtn.c
TARGET = scheduler

all: $(TARGET)

$(TARGET): $(SRC)
	$(CC) $(CFLAGS) -o $(TARGET) $(SRC)

clean:
	rm -f $(TARGET) $(TARGET).exe

test: $(TARGET)
	./$(TARGET) tests/input/test1.txt tests/output_test1_fcfs.txt 1
	./$(TARGET) tests/input/test2.txt tests/output_test2_fcfs.txt 1
	./$(TARGET) tests/input/test1.txt tests/output_test1_srtn.txt 4
	./$(TARGET) tests/input/test2.txt tests/output_test2_srtn.txt 4

.PHONY: all clean test
