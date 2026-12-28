"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessTimeToLiveResetted
    target = SennaProcessTarget()
