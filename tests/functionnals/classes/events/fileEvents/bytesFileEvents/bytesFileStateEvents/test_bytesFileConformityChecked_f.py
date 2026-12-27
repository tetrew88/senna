"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileConformityChecked
    target = BytesFileTarget()
