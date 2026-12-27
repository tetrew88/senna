"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileAccessEvents.bytesFileRead import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileRead_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileRead

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileRead
    target = BytesFileTarget()
