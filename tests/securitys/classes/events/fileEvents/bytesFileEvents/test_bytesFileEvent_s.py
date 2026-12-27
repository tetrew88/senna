"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileEvent
    target = BytesFileTarget()
