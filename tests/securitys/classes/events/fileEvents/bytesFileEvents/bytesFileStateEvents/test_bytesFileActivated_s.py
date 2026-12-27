"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileActivated
    target = BytesFileTarget()
