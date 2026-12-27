"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileTimeToLiveUpdated
    target = BytesFileTarget()
