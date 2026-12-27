"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileConformityChecked
    target = BytesLogFileTarget()
