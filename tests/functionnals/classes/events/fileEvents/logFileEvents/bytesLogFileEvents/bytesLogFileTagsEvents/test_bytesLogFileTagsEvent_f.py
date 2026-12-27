"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileTagsEvents.bytesLogFileTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileTagsEvent
    target = BytesLogFileTarget()
