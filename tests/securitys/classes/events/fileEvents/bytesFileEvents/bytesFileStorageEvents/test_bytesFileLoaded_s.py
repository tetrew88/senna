"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStorageEvents.bytesFileLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileLoaded
    target = BytesFileTarget()
