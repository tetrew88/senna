"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileTagsEvents.bytesLogFileTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileTagAdded
    target = BytesLogFileTarget()
