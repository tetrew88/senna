"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileActivated
    target = BytesFileTarget()
