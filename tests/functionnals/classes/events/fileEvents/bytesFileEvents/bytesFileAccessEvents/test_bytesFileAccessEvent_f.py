"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileAccessEvents.bytesFileAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileAccessEvent
    target = BytesFileTarget()
