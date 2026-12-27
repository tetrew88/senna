"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileStateChanged
    target = BytesLogFileTarget()
