"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileDisabled
    target = BytesFileTarget()
