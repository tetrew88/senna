"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStorageEvents.bytesFileSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileSaved
    target = BytesFileTarget()
