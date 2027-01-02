"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteAccessErrors.failedCheckNoteChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckNoteChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckNoteChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckNoteChecksum
    target = NoteTarget()
    mothers = (NoteAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "noteAccessError",
        "event": "failed check note checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check note checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check note checksum error"
    }
