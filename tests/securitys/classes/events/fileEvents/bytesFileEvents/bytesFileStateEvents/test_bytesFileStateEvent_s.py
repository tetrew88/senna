"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileStateEvent
    target = BytesFileTarget()
