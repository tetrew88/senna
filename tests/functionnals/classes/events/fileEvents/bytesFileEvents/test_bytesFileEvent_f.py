"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileEvent
    target = BytesFileTarget()
