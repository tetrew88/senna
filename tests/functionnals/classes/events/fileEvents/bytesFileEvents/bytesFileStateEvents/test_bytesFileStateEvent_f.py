"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileStateEvent
    target = BytesFileTarget()
