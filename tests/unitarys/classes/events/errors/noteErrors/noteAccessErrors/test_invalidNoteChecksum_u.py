"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteAccessErrors.invalidNoteChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidNoteChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidNoteChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidNoteChecksum
    target = NoteTarget()
    mothers = (NoteAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "noteAccessError",
        "event": "invalid note checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid note checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid note checksum error"
    }
