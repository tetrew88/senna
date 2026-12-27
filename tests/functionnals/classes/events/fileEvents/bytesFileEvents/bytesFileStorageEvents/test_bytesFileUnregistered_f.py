"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStorageEvents.bytesFileUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileUnregistered
    target = BytesFileTarget()
