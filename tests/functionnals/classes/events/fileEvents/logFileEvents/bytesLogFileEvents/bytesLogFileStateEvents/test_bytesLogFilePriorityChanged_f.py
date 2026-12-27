"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFilePriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFilePriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFilePriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFilePriorityChanged
    target = BytesLogFileTarget()
