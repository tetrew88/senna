"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessExpired
    target = SennaProcessTarget()
