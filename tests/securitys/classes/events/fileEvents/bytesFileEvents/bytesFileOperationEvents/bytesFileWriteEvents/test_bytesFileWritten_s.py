"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileOperationEvents.bytesFileWriteEvents.bytesFileWritten import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileWritten_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileWritten

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileWritten
    target = BytesFileTarget()
