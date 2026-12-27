"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileTagsEvents.bytesFileTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileTagAdded
    target = BytesFileTarget()
