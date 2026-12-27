"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileUpdated
    target = BytesFileTarget()
