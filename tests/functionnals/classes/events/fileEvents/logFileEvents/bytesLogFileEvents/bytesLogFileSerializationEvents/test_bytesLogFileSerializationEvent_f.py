"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileSerializationEvents.bytesLogFileSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileSerializationEvent
    target = BytesLogFileTarget()
