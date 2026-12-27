"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileTagsEvents.bytesLogFileTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileTagAdded
    target = BytesLogFileTarget()
