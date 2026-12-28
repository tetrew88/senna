"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessCloned
    target = SennaProcessTarget()
