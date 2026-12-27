"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileTagsEvents.bytesFileTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileTagsUpdated
    target = BytesFileTarget()
    mothers = (FileTagsUpdated, BytesFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "bytesFileTagsEvent",
        "event": "bytes file tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file tags updated event",
        "classDescription": "class contained all basic information/functinality of a bytes file tags updated event"
    }
