"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostActivated
    target = HostTarget()
