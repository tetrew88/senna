"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileTagsEvents.bytesFileTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileTagsEvent
    target = BytesFileTarget()
