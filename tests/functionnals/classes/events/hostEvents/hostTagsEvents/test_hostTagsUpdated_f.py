"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostTagsEvents.hostTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostTagsUpdated
    target = HostTarget()
