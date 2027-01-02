"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteLifeCycleEvents.noteCloned import *
from tests.commons.commonOperationTests_u import *

class Test_noteCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the NoteCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = NoteCloned
    target = NoteTarget()
    mothers = (NoteLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "noteLifeCycleEvent",
        "event": "note cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note cloned event",
        "classDescription": "class contained all basic information/functinality of a note cloned event"
    }
