"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileTimeToLiveResetted
    target = BytesFileTarget()
