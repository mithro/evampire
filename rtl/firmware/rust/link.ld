/* The Rust firmware runs in place from the SPI flash, after the 8-byte
 * header (length, CRC) that the BIOS checks, and keeps its data in the
 * SRAM. firmware_regions.ld, written by evampire_rtl/firmware.py, gives the
 * two regions: "flash" and "sram".
 *
 * SPDX-License-Identifier: Apache-2.0
 */
ENTRY(_start)

INCLUDE firmware_regions.ld

SECTIONS
{
	.text :
	{
		KEEP(*(.text.start))
		*(.text .text.*)
	} > flash

	.rodata :
	{
		. = ALIGN(8);
		*(.rodata .rodata.* .srodata .srodata.*)
		. = ALIGN(8);
	} > flash

	.data :
	{
		. = ALIGN(8);
		_fdata = .;
		*(.data .data.* .sdata .sdata.*)
		. = ALIGN(8);
		_edata = .;
	} > sram AT > flash

	.bss (NOLOAD) :
	{
		. = ALIGN(8);
		_fbss = .;
		*(.bss .bss.* .sbss .sbss.* COMMON)
		. = ALIGN(8);
		_ebss = .;
	} > sram

	/DISCARD/ :
	{
		*(.eh_frame .eh_frame_hdr .comment)
	}
}

PROVIDE(_fstack = ORIGIN(sram) + LENGTH(sram));
PROVIDE(_fdata_rom = LOADADDR(.data));
