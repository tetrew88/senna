"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStorageEvents.bytesFileRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileRegistered
    target = BytesFileTarget()
