"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileConformityChecked
    target = BytesFileTarget()
