"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.noteReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteReadOnlyError
    target = NoteTarget()
    mothers = (NoteStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "noteStateError",
        "event": "note read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of note read only error",
        "classDescription": "class contained all basic information/functinality of a note read only error"
    }
