"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStorageEvents.bytesFileRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileRegistered
    target = BytesFileTarget()
