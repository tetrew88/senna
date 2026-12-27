"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileTagsEvents.bytesFileTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileTagAdded
    target = BytesFileTarget()
