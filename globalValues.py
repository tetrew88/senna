"""extra import"""
import codecs
from datetime import datetime, timezone

"""language and encoding values"""
LANGUAGE = "fr"
BYTES_ENCODING = "utf-8"

"""class values"""
BASIC_SOURCE_NAME = "senna core"

# text given by str() when a class is not conform
NOT_CONFORM_TEXT = "class not conform"

"""level values"""
# used by classLevel, eventLevel and priority
LEVEL_DEFAULT = 0
LEVEL_LOW = 1
LEVEL_MEDIUM = 2
LEVEL_HIGH = 3

"""error code values"""
# same meaning as the codes of the web (http)
CODE_BAD_REQUEST = 400
CODE_ACCESS_DENIED = 403
CODE_NOT_FOUND = 404
CODE_CONFLICT = 409
CODE_EXPIRED = 410
CODE_UNKNOWN_FORMAT = 415
CODE_NOT_CONFORM = 422
CODE_LOCKED = 423
CODE_FAILURE = 500

"""time values"""
SECONDS_PER_MINUTE = 60
SECONDS_PER_HOUR = 3600
SECONDS_PER_DAY = 86400

# origin of the timestamps
UTC_EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)

# formats of the texts made to be read by a user, from the shortest to the longest
TEXT_FORMATS = ["short", "medium", "long", "full"]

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

"""log values"""
# levels of the entries of a log, from the least important to the most important
LOG_LEVELS = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
BASIC_LOG_LEVEL = "INFO"
MINIMUM_LOG_LEVEL = "DEBUG"

# number of old log files kept by the rotation
MAX_LOG_ARCHIVES = 5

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
