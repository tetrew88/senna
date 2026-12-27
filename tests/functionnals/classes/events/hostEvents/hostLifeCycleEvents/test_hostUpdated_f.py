"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostLifeCycleEvents.hostUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostUpdated
    target = HostTarget()
