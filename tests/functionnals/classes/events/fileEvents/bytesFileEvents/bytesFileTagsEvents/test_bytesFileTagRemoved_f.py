"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileTagsEvents.bytesFileTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileTagRemoved
    target = BytesFileTarget()
