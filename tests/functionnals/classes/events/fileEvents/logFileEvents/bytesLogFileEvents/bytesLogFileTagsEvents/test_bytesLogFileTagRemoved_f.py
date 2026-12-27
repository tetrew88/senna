"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileTagsEvents.bytesLogFileTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileTagRemoved
    target = BytesLogFileTarget()
