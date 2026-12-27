"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileTimeToLiveUpdated
    target = BytesFileTarget()
