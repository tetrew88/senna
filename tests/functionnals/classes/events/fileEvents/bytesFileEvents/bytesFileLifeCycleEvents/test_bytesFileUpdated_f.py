"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileUpdated
    target = BytesFileTarget()
