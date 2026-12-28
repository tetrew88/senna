"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessTimeToLiveUpdated
    target = SennaProcessTarget()
