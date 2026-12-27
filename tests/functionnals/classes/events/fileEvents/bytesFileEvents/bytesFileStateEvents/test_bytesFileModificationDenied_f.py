"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileModificationDenied
    target = BytesFileTarget()
