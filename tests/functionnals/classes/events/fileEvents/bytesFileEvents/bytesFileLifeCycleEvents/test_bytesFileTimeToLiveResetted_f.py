"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileTimeToLiveResetted
    target = BytesFileTarget()
