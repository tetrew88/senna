"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileDisabled
    target = BytesFileTarget()
