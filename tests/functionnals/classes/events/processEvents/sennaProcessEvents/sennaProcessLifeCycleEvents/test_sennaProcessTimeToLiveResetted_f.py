"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessTimeToLiveResetted
    target = SennaProcessTarget()
