"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStorageEvents.bytesFileUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileUnregistered
    target = BytesFileTarget()
