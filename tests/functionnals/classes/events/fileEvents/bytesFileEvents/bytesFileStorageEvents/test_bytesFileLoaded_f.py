"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStorageEvents.bytesFileLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileLoaded
    target = BytesFileTarget()
