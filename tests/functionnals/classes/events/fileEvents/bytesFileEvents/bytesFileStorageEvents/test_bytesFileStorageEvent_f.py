"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStorageEvents.bytesFileStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileStorageEvent
    target = BytesFileTarget()
