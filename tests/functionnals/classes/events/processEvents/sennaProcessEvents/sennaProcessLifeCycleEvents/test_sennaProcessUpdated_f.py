"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessUpdated
    target = SennaProcessTarget()
