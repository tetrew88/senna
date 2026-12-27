"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFilePriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFilePriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFilePriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFilePriorityChanged
    target = BytesFileTarget()
