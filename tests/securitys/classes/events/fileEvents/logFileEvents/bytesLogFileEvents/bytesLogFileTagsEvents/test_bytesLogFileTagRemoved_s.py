"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileTagsEvents.bytesLogFileTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileTagRemoved
    target = BytesLogFileTarget()
