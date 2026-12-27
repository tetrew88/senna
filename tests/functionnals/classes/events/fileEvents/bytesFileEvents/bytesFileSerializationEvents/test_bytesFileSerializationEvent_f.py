"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileSerializationEvents.bytesFileSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileSerializationEvent
    target = BytesFileTarget()
