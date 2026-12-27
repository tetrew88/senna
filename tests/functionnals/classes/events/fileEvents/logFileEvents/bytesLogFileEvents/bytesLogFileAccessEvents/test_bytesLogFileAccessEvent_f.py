"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileAccessEvents.bytesLogFileAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileAccessEvent
    target = BytesLogFileTarget()
