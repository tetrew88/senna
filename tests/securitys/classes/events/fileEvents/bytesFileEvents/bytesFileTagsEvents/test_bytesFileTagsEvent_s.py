"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileTagsEvents.bytesFileTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileTagsEvent
    target = BytesFileTarget()
