"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileCreated
    target = BytesFileTarget()
