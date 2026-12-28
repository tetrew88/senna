"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessTimeToLiveUpdated
    target = SennaProcessTarget()
