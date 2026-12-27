"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileOperationEvents.bytesFileWriteEvents.bytesFileAppended import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileAppended_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileAppended

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileAppended
    target = BytesFileTarget()
