"""extra import"""
import codecs

"""file and folder values"""
# number of bytes read at each time: a very big file is never loaded in memory
FILE_CHUNK_SIZE = 8192

# keep only the permissions of a file or of a folder (read, write, execute)
PERMISSIONS_MASK = 0o777

# value of a junction in the st_reparse_tag given by Windows: a junction is a link between two folders
WINDOWS_JUNCTION_TAG = 0xA0000003

# invisible character added by some Windows editors at the beginning of a text file
TEXT_BOM = "\ufeff"

"""json values"""
# number of spaces at the beginning of the lines of a json file
JSON_INDENT = 4

"""bytes file values"""
# number of bytes read at the beginning of the file: a very big file is never loaded in memory
BYTES_SAMPLE_SIZE = 8192

# control characters never found in a text file (all except \a \b \t \n \v \f \r and escape)
BYTES_BINARY_CHARACTERS = frozenset(range(32)) - {7, 8, 9, 10, 11, 12, 13, 27} | {127}

# a text file in utf-16 or utf-32 contains null bytes: only these marks allow to recognize it
BYTES_TEXT_MARKS = (codecs.BOM_UTF8, codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE, codecs.BOM_UTF32_LE, codecs.BOM_UTF32_BE)

# (format, ((position in the file, awaited bytes), ...))
BYTES_FORMAT_SIGNATURES = (
    ("png", ((0, b"\x89PNG\r\n\x1a\n"),)),
    ("jpeg", ((0, b"\xff\xd8\xff"),)),
    ("gif", ((0, b"GIF87a"),)),
    ("gif", ((0, b"GIF89a"),)),
    ("webp", ((0, b"RIFF"), (8, b"WEBP"))),
    ("tiff", ((0, b"II*\x00"),)),
    ("tiff", ((0, b"MM\x00*"),)),
    ("bmp", ((0, b"BM"),)),
    ("ico", ((0, b"\x00\x00\x01\x00"),)),
    ("pdf", ((0, b"%PDF-"),)),
    ("zip", ((0, b"PK\x03\x04"),)),
    ("zip", ((0, b"PK\x05\x06"),)),
    ("gzip", ((0, b"\x1f\x8b"),)),
    ("bzip2", ((0, b"BZh"), (4, b"1AY&SY"))),
    ("xz", ((0, b"\xfd7zXZ\x00"),)),
    ("7z", ((0, b"7z\xbc\xaf\x27\x1c"),)),
    ("rar", ((0, b"Rar!\x1a\x07"),)),
    ("tar", ((257, b"ustar"),)),
    ("wav", ((0, b"RIFF"), (8, b"WAVE"))),
    ("mp3", ((0, b"ID3"),)),
    ("ogg", ((0, b"OggS"),)),
    ("flac", ((0, b"fLaC"),)),
    ("mp4", ((4, b"ftyp"),)),
    ("sqlite", ((0, b"SQLite format 3\x00"),)),
    ("exe", ((0, b"MZ"),)),
    ("elf", ((0, b"\x7fELF"),))
)
