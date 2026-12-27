"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileCreated
    target = BytesFileTarget()
