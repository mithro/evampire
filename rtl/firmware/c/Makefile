# The C firmware, built against a LiteX build's software tree: its compiler
# flags, generated headers and libraries. evampire_rtl/firmware.py runs it
# in <build>/software/firmware-c with BUILDINC_DIRECTORY and SRC_DIR set.
#
# SPDX-License-Identifier: Apache-2.0

include $(BUILDINC_DIRECTORY)/generated/variables.mak
include $(SOC_DIRECTORY)/software/common.mak

vpath %.c $(SRC_DIR)

OBJECTS = crt0.o main.o policy.o net.o
LIBRARIES = libc libcompiler_rt libbase

all: firmware.bin

%.bin: %.elf
	$(OBJCOPY) -O binary $< $@

firmware.elf: $(SRC_DIR)/linker.ld $(OBJECTS)
	$(CC) $(LDFLAGS) -L. -T $(SRC_DIR)/linker.ld -N -o $@ \
		$(OBJECTS) \
		$(LIBRARIES:%=-L../%) \
		-Wl,--start-group $(LIBRARIES:lib%=-l%) -Wl,--end-group \
		-Wl,--gc-sections \
		-Wl,-Map,$@.map

crt0.o: $(CPU_DIRECTORY)/crt0.S
	$(assemble)

%.o: %.c
	$(compile)

clean:
	$(RM) $(OBJECTS) firmware.elf firmware.bin .*~ *~

.PHONY: all clean
