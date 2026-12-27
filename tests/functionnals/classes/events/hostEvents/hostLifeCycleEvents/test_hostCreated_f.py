"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostLifeCycleEvents.hostCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostCreated
    target = HostTarget()
