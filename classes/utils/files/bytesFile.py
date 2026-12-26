"""extra import"""
import codecs
import json
from pathlib import Path

"""core imports"""
from classes.utils.files.file import *
from classes.tools.fileTools.bytesFileTool import BytesFileTool

"""basic values"""
BASIC_DESCRIPTION = "instance of bytes file"
BASIC_CLASS_DESCRIPTION = "class contained all informations of a bytes file of the disk"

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

class BytesFile(File):
    """
        class contained all informations of a bytes file of the disk, searched with the FileTool and the BytesFileTool:
            heritage:
                MainClass
                File

            parameters:
                id: int
                readOnly: bool
                isActive: bool
                instanceVersion: int
                classId: int
                classCode: int
                classLevel: int
                className: str
                classDescription: str
                classType: str
                description: str
                extraData: dict
                tags: list
                sourceName: str
                timeToLive: int
                priority: int

                filePath: str
                includeChecksum: bool

            properties:
                readOnly: allow to know is the class was lock (bool)

                identifications informations:
                    id: id of the element (int)
                    uuid: uuid of the element (str) (readonly)
                    sourceName: identification of the source of the class (str)

                life cycle of the class:
                    timeToLive: time validity of the element (int(0: immortal))
                    instantiationDatetime: datetime creation of the class (datetime) (readonly)
                    strInstantiationDatetime (str) (readonly)
                    instantiationDatetimeIsoFormat (str) (readonly)

                    update informations:
                        instanceVersion: instanceVersion of the class (int)
                        lastModificationDatetime: datetime of the last modification of the class (datetime)
                        strLastModificationDatetime (str) (readonly)
                        lastModificationDatetimeIsoFormat (str) (readonly)

                main class informations:
                    classType: type of class (str)
                    classId: id of the class (int)
                    classCode: code of the class (int(hexa))
                    classLevel: level of the class (int (0: default 1: low, 2: medium, 3: high))
                    className: name of the class (str)
                    classDescription: description of the class (str)

                file informations (snapshot of the file at the last search):
                    includeChecksum: allow to know if the content of the file is read for compute fileChecksum at the next search (bool)
                    filePath: absolute path of the file, the link itself if the file is a symbolic link (str)
                    fileRealPath: real path of the file, target of the link if the file is a symbolic link (str) (readonly)
                    fileDirectory: path of the parent directory of the file (str) (readonly)
                    fileName: name of the file with the extension (str) (readonly)
                    fileBaseName: name of the file without the extension (str) (readonly)
                    fileExtension: extension of the file (str) (readonly)
                    fileSize: size of the file in bytes, -1 if the file is not found (int) (readonly)
                    filePermissions: octal permissions of the file, "" if the file is not found (str) (readonly)
                    fileChecksum: SHA-256 checksum of the content of the file, "" if not computed (str) (readonly)
                    fileExists: allow to know if the file was found on the disk (bool) (readonly)
                    fileIsReadable: allow to know if the file is readable (bool) (readonly)
                    fileIsWritable: allow to know if the file is writable (bool) (readonly)
                    fileIsExecutable: allow to know if the file is executable (bool) (readonly)
                    fileIsSymlink: allow to know if the file is a symbolic link (bool) (readonly)
                    fileCreationDatetime: creation datetime of the file (on Linux: last change of the metadata if the system does not give the creation) (datetime or None) (readonly)
                    fileCreationDatetimeIsoFormat (str) (readonly)
                    fileModificationDatetime: datetime of the last modification of the file (datetime or None) (readonly)
                    fileModificationDatetimeIsoFormat (str) (readonly)
                    fileAccessDatetime: datetime of the last access of the file (datetime or None) (readonly)
                    fileAccessDatetimeIsoFormat (str) (readonly)

                bytes informations (snapshot of the content at the last search, the bytes of the file are never kept, only the beginning of the file is read, whatever includeChecksum):
                    bytesIsAnalyzed: allow to know if the beginning of the file was read, False if the file is not found or not readable (bool) (readonly)
                    bytesFormat: format recognized with the first bytes, whatever the extension (png, pdf, zip, exe...: see BYTES_FORMAT_SIGNATURES), "" if the format is not recognized (str) (readonly)
                    bytesIsBinary: allow to know if the content is binary, False for a text, an empty file or a file not analyzed (bool) (readonly)

                extra:
                    description: description element (str)
                    extraData: used for stock extra data of the element(dict)
                    tags: list of tag (list(str))
                    checksum: checksum of the class (str)
                    priority: priority of the element (int (0: default 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the element is active (bool)
                    isConform: allow to know if the class is conform (bool) (readOnly)
                    isExpired: allow to know if the class is expired (bool) (readOnly)

            methods:
                __init__: init of the class, search the informations of the file on the disk

                static methods:
                    check_attribute_type_conformity: method used for check the conformity of an attribute (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, without search on the disk (return: BytesFile)
                    __init_from_json__: method used for initialize the class from json value, without search on the disk (return: BytesFile)
                    __init_from_bytes__: method used for initialize the class from bytes value, without search on the disk (return: BytesFile)
                    normalize_path: method used for get the absolute path of a file without follow the link (return: str)
                    read_bytes_sample: method used for read only the beginning of a file on the disk (return: bytes, defaultValue if the reading failed)
                    search_bytes_format: method used for recognize a format with the first bytes of a file (return: str)
                    is_bytes_binary: method used for know if the first bytes of a file are binary (return: bool)
                    search_bytes_informations: method used for search the informations of the content of a file on the disk (return: dict)
                    search_file_informations: method used for search all the informations of a bytes file on the disk (return: dict)

                check methods:
                    check_bytesIsAnalyzed_conformity: method used for check the conformity of the bytesIsAnalyzed attribute (return: bool)
                    check_bytesFormat_conformity: method used for check the conformity of the bytesFormat attribute (return: bool)
                    check_bytesIsBinary_conformity: method used for check the conformity of the bytesIsBinary attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                restore methods:
                    restore_file_informations: method used for set the informations of the file and of its content from a dict (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict)

                base methods:
                    __str__
    """

    def __init__(self, filePath: str = "", includeChecksum: bool = True, id: int = 0, readOnly: bool = True, classType: str = "BytesFile", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "BytesFile", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = "senna core", timeToLive: int = 0, priority: int = 0):
        try:
            File.__init__(self,
                          filePath=filePath,
                          includeChecksum=includeChecksum,
                          id=id,
                          readOnly=readOnly,
                          classType=classType,
                          description=description,
                          extraData=extraData,
                          classId=classId,
                          classLevel=classLevel,
                          classCode=classCode,
                          className=className,
                          isActive=isActive,
                          instanceVersion=instanceVersion,
                          classDescription=classDescription,
                          tags=tags,
                          sourceName=sourceName,
                          timeToLive=timeToLive,
                          priority=priority
                          )
        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    BytesFile
        """
        self = False

        try:
            if BytesFile.check_attribute_type_conformity(data, dict):
                try:
                    self = BytesFile(
                        id=data["id"],
                        includeChecksum=data["includeChecksum"],
                        readOnly=data["readOnly"],
                        classType=data["classType"],
                        classId=data["classId"],
                        classCode=data["classCode"],
                        classLevel=data["classLevel"],
                        className=data["className"],
                        classDescription=data["classDescription"],
                        description=data["description"],
                        extraData=data["extraData"],
                        isActive=data["isActive"],
                        instanceVersion=data["instanceVersion"],
                        tags=data["tags"],
                        sourceName=data["sourceName"],
                        timeToLive=data["timeToLive"],
                        priority=data["priority"]
                    )
                    self.restore_file_informations(data)
                    self.restore_identity(data)
                except Exception as error:
                    raise error
            else:
                raise TypeError("data must be dict")

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_json__(data):
        """
            method used for init the class from a json value

                return:
                    BytesFile
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = BytesFile.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    BytesFile
        """
        self = dictData = False

        try:
            if BytesFile.check_attribute_type_conformity(data, bytes):
                self = BytesFile.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    @staticmethod
    def read_bytes_sample(filePath: str, defaultValue=False):
        """
            method used for read only the beginning of a file on the disk (BYTES_SAMPLE_SIZE bytes)
            (BytesFileTool.read_bytes_file load all the content in memory)

                return:
                    bytes (defaultValue if the reading failed)
        """
        sample = defaultValue

        if BytesFileTool.file_exists(filePath):
            try:
                with Path(filePath).open("rb") as fileHandle:
                    sample = fileHandle.read(BYTES_SAMPLE_SIZE)
            except Exception:
                sample = defaultValue

        return sample

    @staticmethod
    def is_bytes_binary(sample: bytes):
        """
            method used for know if the first bytes of a file are binary

                return:
                    bool
        """
        isBinary = False

        if BytesFile.check_attribute_type_conformity(sample, bytes) and not sample.startswith(BYTES_TEXT_MARKS):
            # a pdf can begin with only text characters
            isBinary = sample.startswith(b"%PDF-") or not BYTES_BINARY_CHARACTERS.isdisjoint(sample)

        return isBinary

    @staticmethod
    def search_bytes_format(sample: bytes):
        """
            method used for recognize a format with the first bytes of a file

                return:
                    str ("" if the format is not recognized)
        """
        bytesFormat = ""

        # a text can begin with the letters of a signature (BM, MZ, ID3...)
        if BytesFile.is_bytes_binary(sample):
            for formatName, signature in BYTES_FORMAT_SIGNATURES:
                if all(sample.startswith(awaitedBytes, position) for position, awaitedBytes in signature):
                    bytesFormat = formatName
                    break

        return bytesFormat

    @staticmethod
    def search_bytes_informations(filePath: str):
        """
            method used for search the informations of the content of a file on the disk, with only the beginning of the file

                return:
                    dict
        """
        failedRead = object()

        # b"" is an empty file: only failedRead is a failure
        sample = BytesFile.read_bytes_sample(filePath, defaultValue=failedRead)

        return {
            'bytesIsAnalyzed': sample is not failedRead,
            'bytesFormat': BytesFile.search_bytes_format(sample),
            'bytesIsBinary': BytesFile.is_bytes_binary(sample)
        }

    @staticmethod
    def search_file_informations(filePath: str, includeChecksum: bool = True):
        """
            method used for search all the informations of a bytes file on the disk with the FileTool and the BytesFileTool

                return:
                    dict
        """
        informations = File.search_file_informations(filePath, includeChecksum)
        informations.update(BytesFile.search_bytes_informations(informations["filePath"]))

        return informations

    ###Properties###
    @property
    def bytesIsAnalyzed(self):
        return self._bytesIsAnalyzed

    @bytesIsAnalyzed.setter
    def bytesIsAnalyzed(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def bytesFormat(self):
        return self._bytesFormat

    @bytesFormat.setter
    def bytesFormat(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def bytesIsBinary(self):
        return self._bytesIsBinary

    @bytesIsBinary.setter
    def bytesIsBinary(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_bytesIsAnalyzed_conformity(self):
        bytesIsAnalyzedIsConform = False

        if self.check_attribute_type_conformity(self.bytesIsAnalyzed, bool):
            bytesIsAnalyzedIsConform = True

        return bytesIsAnalyzedIsConform

    def check_bytesFormat_conformity(self):
        bytesFormatIsConform = False

        if self.check_attribute_type_conformity(self.bytesFormat, str):
            bytesFormatIsConform = True

        return bytesFormatIsConform

    def check_bytesIsBinary_conformity(self):
        bytesIsBinaryIsConform = False

        if self.check_attribute_type_conformity(self.bytesIsBinary, bool):
            bytesIsBinaryIsConform = True

        return bytesIsBinaryIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if File.check_attributes_conformity(self):
            if (self.check_bytesIsAnalyzed_conformity() and self.check_bytesFormat_conformity()
                    and self.check_bytesIsBinary_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """restore methods"""
    def restore_file_informations(self, data: dict):
        """
            method used for set the informations of the file and of its content from a dict, without search on the disk

                return:
                    bool
        """
        success = False

        if self.check_attribute_type_conformity(data["bytesIsAnalyzed"], bool) == False:
            raise TypeError("bytesIsAnalyzed must be bool")

        if self.check_attribute_type_conformity(data["bytesFormat"], str) == False:
            raise TypeError("bytesFormat must be str")

        if self.check_attribute_type_conformity(data["bytesIsBinary"], bool) == False:
            raise TypeError("bytesIsBinary must be bool")

        if File.restore_file_informations(self, data):
            self._bytesIsAnalyzed = data["bytesIsAnalyzed"]
            self._bytesFormat = data["bytesFormat"]
            self._bytesIsBinary = data["bytesIsBinary"]
            success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = File.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'bytesIsAnalyzed': self.bytesIsAnalyzed,
                    'bytesFormat': self.bytesFormat,
                    'bytesIsBinary': self.bytesIsBinary
                }

                data.update(superData)

        return data

    """base methods"""
    def __str__(self):
        if self.check_conformity():
            return (f"{File.__str__(self)}\
                bytesIsAnalyzed: {self.bytesIsAnalyzed}\n\
                bytesFormat: {self.bytesFormat}\n\
                bytesIsBinary: {self.bytesIsBinary}\n")
        else:
            return "class not conform"